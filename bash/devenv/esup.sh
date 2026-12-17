sudo sysctl -w vm.max_map_count=262144
docker start es_raw
if [ $? -eq 0  ]
then
    exit 0
fi
docker build -t local/es:6.8 - <<EOF
FROM docker.elastic.co/elasticsearch/elasticsearch:6.8.10
RUN bin/elasticsearch-plugin install analysis-icu
CMD ["elasticsearch"]
EOF
    
docker run --name es_raw -d -p 127.0.0.1:9200:9200 local/es:6.8 
