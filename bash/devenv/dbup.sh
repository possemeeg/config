docker start mysql
if [ $? -eq 0  ]
then
    exit 0
fi
docker run --name mysql -e MYSQL_ROOT_PASSWORD=password -d -p 127.0.0.1:3306:3306 mysql:5.7
