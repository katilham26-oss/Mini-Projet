# HDFS And Hadoop Streaming Commands

## 1. Create The HDFS Project Tree

```bash
hdfs dfs -mkdir -p /mini_project_bigdata/raw
hdfs dfs -mkdir -p /mini_project_bigdata/clean
```

## 2. Upload The Raw Files

```bash
hdfs dfs -put -f data/raw/books_raw.csv /mini_project_bigdata/raw/
hdfs dfs -put -f data/raw/books_raw.json /mini_project_bigdata/raw/
```

## 3. Upload The Clean File

```bash
hdfs dfs -put -f data/clean/books_clean.csv /mini_project_bigdata/clean/
```

## 4. Verify The Files

```bash
hdfs dfs -ls /mini_project_bigdata/raw
hdfs dfs -ls /mini_project_bigdata/clean
```

## 5. Show A Sample Of The Content

```bash
hdfs dfs -cat /mini_project_bigdata/clean/books_clean.csv | head
```

## 6. Analysis 1: Count Books By Category

Remove the old output if it already exists:

```bash
hdfs dfs -rm -r /mini_project_bigdata/output_category_count
```

Run Hadoop Streaming:

```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -input /mini_project_bigdata/clean/books_clean.csv \
  -output /mini_project_bigdata/output_category_count \
  -mapper "python mapreduce/category_count/mapper.py" \
  -reducer "python mapreduce/category_count/reducer.py" \
  -file mapreduce/category_count/mapper.py \
  -file mapreduce/category_count/reducer.py
```

Display the result:

```bash
hdfs dfs -cat /mini_project_bigdata/output_category_count/part-00000
```

## 7. Analysis 2: Average Price By Category

Remove the old output if it already exists:

```bash
hdfs dfs -rm -r /mini_project_bigdata/output_average_price
```

Run Hadoop Streaming:

```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -input /mini_project_bigdata/clean/books_clean.csv \
  -output /mini_project_bigdata/output_average_price \
  -mapper "python mapreduce/average_price/mapper.py" \
  -reducer "python mapreduce/average_price/reducer.py" \
  -file mapreduce/average_price/mapper.py \
  -file mapreduce/average_price/reducer.py
```

Display the result:

```bash
hdfs dfs -cat /mini_project_bigdata/output_average_price/part-00000
```

## Notes

- If your Hadoop node uses `python3`, replace `python` with `python3`
- If your environment does not define `$HADOOP_HOME`, use the full path to the streaming jar
- On Windows, these commands are mainly for documentation or for execution inside a Linux-based Hadoop environment

