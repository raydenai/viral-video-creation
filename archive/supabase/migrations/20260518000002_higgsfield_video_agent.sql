-- =============================================================================
-- Higgsfield Video Agent — quota, render audit, and tenant Soul ID storage
--
-- Three tables backing the P0 Higgsfield video agent:
--   1. tenant_higgsfield_quotas    — per-tenant credit budget gate
--   2. higgsfield_render_audit     — every render call (cost, URL, errors)
--   3. tenant_soul_ids             — per-tenant trained Soul ID (face) refs
--
-- All tables are RLS-isolated by tenant via get_current_org_id(). Service-role
-- bypass policy is added so the worker (running outside a user request) can
-- update training status.
-- =============================================================================

BEGIN;

-- =============================================================================
-- 1. Per-tenant Higgsfield credit quotas
-- =============================================================================
CREATE TABLE IF NOT EXISTS tenant_higgsfield_quotas (
    tenant_id           UUID PRIMARY KEY REFERENCES organizations(id) ON DELETE CASCADE,
    monthly_credit_cap  INTEGER  NOT NULL DEFAULT 500,
    credits_used        INTEGER  NOT NULL DEFAULT 0,
    period_start        DATE     NOT NULL DEFAULT date_trunc('month', NOW())::date,
    paused              BOOLEAN  NOT NULL DEFAULT FALSE,
    paused_reason       TEXT,
    updated_at          TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT credits_used_non_negative CHECK (credits_used >= 0),
    CONSTRAINT monthly_cap_non_negative  CHECK (monthly_credit_cap >= 0)
);

ALTER TABLE tenant_higgsfield_quotas ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS higgsfield_quotas_tenant_isolation ON tenant_higgsfield_quotas;
CREATE POLICY higgsfield_quotas_tenant_isolation ON tenant_higgsfield_quotas
    FOR ALL
    USING (tenant_id = get_current_org_id())
    WITH CHECK (tenant_id = get_current_org_id());

DROP POLICY IF EXISTS higgsfield_quotas_service_role ON tenant_higgsfield_quotas;
CREATE POLICY higgsfield_quotas_service_role ON tenant_higgsfield_quotas
    FOR ALL TO service_role
    USING (TRUE)
    WITH CHECK (TRUE);

COMMENT ON TABLE tenant_higgsfield_quotas IS
    'Per-tenant Higgsfield credit budget. credits_used resets when period_start rolls into a new month (handled in service code).';
COMMENT ON COLUMN tenant_higgsfield_quotas.paused IS
    'Hard kill-switch — when TRUE, no Higgsfield call is dispatched for the tenant regardless of remaining budget.';

-- =============================================================================
-- 2. Render audit log
-- =============================================================================
CREATE TABLE IF NOT EXISTS higgsfield_render_audit (
    id              BIGSERIAL PRIMARY KEY,
    tenant_id       UUID NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    user_id         UUID REFERENCES users(id),
    model           TEXT NOT NULL,
    prompt          TEXT NOT NULL,
    aspect_ratio    TEXT,
    duration_s      INTEGER,
    quality         TEXT,
    image_url       TEXT,
    soul_id_ref     TEXT,
    credits_quoted  INTEGER,
    credits_charged INTEGER,
    output_url      TEXT,
    job_id          TEXT,
    status          TEXT NOT NULL DEFAULT 'pending', -- pending | success | failed
    error           TEXT,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    completed_at    TIMESTAMPTZ
);

CREATE INDEX IF NOT EXISTS higgsfield_render_audit_tenant_created_idx
    ON higgsfield_render_audit (tenant_id, created_at DESC);

CREATE INDEX IF NOT EXISTS higgsfield_render_audit_status_idx
    ON higgsfield_render_audit (status)
    WHERE status = 'pending';

ALTER TABLE higgsfield_render_audit ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS higgsfield_audit_tenant_isolation ON higgsfield_render_audit;
CREATE POLICY higgsfield_audit_tenant_isolation ON higgsfield_render_audit
    FOR ALL
    USING (tenant_id = get_current_org_id())
    WITH CHECK (tenant_id = get_current_org_id());

DROP POLICY IF EXISTS higgsfield_audit_service_role ON higgsfield_render_audit;
CREATE POLICY higgsfield_audit_service_role ON higgsfield_render_audit
    FOR ALL TO service_role
    USING (TRUE)
    WITH CHECK (TRUE);

COMMENT ON TABLE higgsfield_render_audit IS
    'Append-only log of every Higgsfield render call. Always written before charging quota; updated on completion.';

-- =============================================================================
-- 3. Tenant Soul IDs (trained character references)
-- =============================================================================
CREATE TABLE IF NOT EXISTS tenant_soul_ids (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id       UUID NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    display_name    TEXT NOT NULL,                 -- "Founder", "Sarah", brand-creator label
    higgsfield_id   TEXT,                          -- soul_id from CLI; NULL until trained
    status          TEXT NOT NULL DEFAULT 'training', -- training | ready | failed
    error           TEXT,
    image_paths     TEXT[] NOT NULL,               -- input headshot URLs (Drive / storage)
    created_by      UUID REFERENCES users(id),
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    ready_at        TIMESTAMPTZ,
    UNIQUE(tenant_id, display_name),
    CONSTRAINT tenant_soul_ids_status_valid CHECK (status IN ('training', 'ready', 'failed')),
    CONSTRAINT tenant_soul_ids_min_images   CHECK (array_length(image_paths, 1) >= 5)
);

CREATE INDEX IF NOT EXISTS tenant_soul_ids_tenant_status_idx
    ON tenant_soul_ids (tenant_id, status);

ALTER TABLE tenant_soul_ids ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS tenant_soul_ids_tenant_isolation ON tenant_soul_ids;
CREATE POLICY tenant_soul_ids_tenant_isolation ON tenant_soul_ids
    FOR ALL
    USING (tenant_id = get_current_org_id())
    WITH CHECK (tenant_id = get_current_org_id());

DROP POLICY IF EXISTS tenant_soul_ids_service_role ON tenant_soul_ids;
CREATE POLICY tenant_soul_ids_service_role ON tenant_soul_ids
    FOR ALL TO service_role
    USING (TRUE)
    WITH CHECK (TRUE);

COMMENT ON TABLE tenant_soul_ids IS
    'Trained Soul ID references per tenant. Worker inserts a row immediately on /soul-id POST, then long-polls the Higgsfield CLI to flip status from training -> ready or failed.';
COMMENT ON COLUMN tenant_soul_ids.higgsfield_id IS
    'The soul_id string returned by `higgsfield soul-id create`. Pass this to the avatar param of any video model that supports it.';

COMMIT;
