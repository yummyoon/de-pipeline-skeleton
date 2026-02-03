"""
Sample Spark Job for data processing
"""
from pyspark.sql import SparkSession
import sys
from datetime import datetime


def main():
    """Main Spark job function"""
    
    # Initialize SparkSession
    spark = SparkSession.builder \
        .appName("sample_spark_job") \
        .getOrCreate()
    
    print(f"Spark Job started at {datetime.now()}")
    
    # Example: Read data
    # df = spark.read.csv("/data/raw/sample.csv", header=True, inferSchema=True)
    
    # Example: Simple transformation
    # df_processed = df.select("*")
    
    # Example: Write output
    # df_processed.write.csv("/data/processed/output", mode="overwrite", header=True)
    
    print("Spark Job completed successfully")
    spark.stop()


if __name__ == "__main__":
    main()
