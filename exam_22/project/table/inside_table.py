from project.table.table import Table


class InsideTable(Table):
    MIN_TABLE_NUMBER = 1
    MAX_TABLE_NUMBER = 50

    @property
    def table_number(self):
        return self.__table_number

    @table_number.setter
    def table_number(self, value):
        if not self.MIN_TABLE_NUMBER <= value <= self.MAX_TABLE_NUMBER:
            raise ValueError("Inside table's number must be between 1 and 50 inclusive!")
        self.__table_number = value

