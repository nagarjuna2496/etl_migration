from pyspark.sql import SparkSession
from pyspark.sql.functions import col,when
class SparkETLEngine:
 def __init__(self,name='ETLPlatform'): self.spark=SparkSession.builder.appName(name).getOrCreate()
 def extract(self,url,table,props): return self.spark.read.jdbc(url=url,table=table,properties=props)
 def transform(self,df,mapping=None,null_defaults=None):
  o=df
  for s,t in (mapping or {}).items(): o=o.withColumnRenamed(s,t)
  for c,v in (null_defaults or {}).items(): o=o.withColumn(c,when(col(c).isNull(),v).otherwise(col(c)))
  return o.dropDuplicates()
 def validate(self,s,t): return {'source_count':s.count(),'target_count':t.count()}
 def load(self,df,url,table,props,mode='append'): df.write.jdbc(url=url,table=table,mode=mode,properties=props)
 def reconcile(self,s,t,keys): return {'unmatched_keys': s.select(*keys).subtract(t.select(*keys)).count()}
