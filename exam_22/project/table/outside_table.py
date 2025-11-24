from project.table.table import Table


class OutsideTable(Table):
    MIN_TABLE_NUMBER = 51
    MAX_TABLE_NUMBER = 100

    @property
    def table_number(self):
        return self.__table_number

    @table_number.setter
    def table_number(self, value):
        if not self.MIN_TABLE_NUMBER <= value <= self.MAX_TABLE_NUMBER:
            raise ValueError("Outside table's number must be between 51 and 100 inclusive!")
        self.__table_number = value

