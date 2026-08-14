-- ============================================
-- DAY 29 - SCHEMA VALIDATION
-- ============================================

-- Check whether analytics schema exists
SELECT schema_name
FROM information_schema.schemata
WHERE schema_name = 'analytics';


-- Check required tables
SELECT
    table_schema,
    table_name
FROM information_schema.tables
WHERE table_schema = 'analytics'
ORDER BY table_name;


-- Check table columns
SELECT
    table_name,
    column_name,
    data_type
FROM information_schema.columns
WHERE table_schema = 'analytics'
ORDER BY table_name, ordinal_position;