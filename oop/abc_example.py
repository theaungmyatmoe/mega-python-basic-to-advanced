# Abstract Base Class  - ABC
# ABC when the parent does not want to implement the methods

# Contract (parent)
from abc import ABC, abstractmethod

# contract
class Database(ABC):

    @abstractmethod
    def save(self):
        pass # child class will be impleted


class MySQLDatabase(Database):
    def save(self):
        print('saving data to mysql database')
        # ...
        # implementation

class MongoDatabase(Database):

    def save(self):
        print('saving data to mongo database')
        # ...


mysql = MySQLDatabase()
mysql.save()

mongodb = MongoDatabase()
mongodb.save()
