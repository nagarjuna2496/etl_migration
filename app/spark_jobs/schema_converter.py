SCHEMA_MAP={'mssql_to_postgresql':{'NVARCHAR':'VARCHAR','DATETIME':'TIMESTAMP'},'oracle_to_mysql':{'NUMBER':'DECIMAL'},'db2_to_snowflake':{'GRAPHIC':'VARCHAR'},'mysql_to_azure_sql':{'TEXT':'NVARCHAR(MAX)'}}
def convert_datatype(path,dtype): return SCHEMA_MAP.get(path,{}).get(dtype.upper(),dtype)
