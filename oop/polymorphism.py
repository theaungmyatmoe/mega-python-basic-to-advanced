from abc import ABC, abstractmethod


# Interface, Contract စာချုပ်
class Database(ABC):

    @abstractmethod
    def save(self, data):
        pass


class MySQLDatabase(Database):
    def save(self, data):
        print('saving data to mysql database')


class MongoDatabase(Database):
    def save(self, data):
        print('saving data to mongo database')


# polymorphic
def save_file_to_db(data, databases):
    for database in databases:
        print(database)
        database.save(data)


mysql_db = MySQLDatabase()
mongo_db = MongoDatabase()
save_file_to_db('data', [mysql_db, mongo_db])
