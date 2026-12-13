class QueryBuilder:
    def __init__(self, table):
        self.table = table
        self.conditions = []
        self.order = None
        self.limit_value = None

    def where(self, condition):
        self.conditions.append(condition)
        return self

    def order_by(self, column):
        self.order = column
        return self

    def limit(self, n):
        self.limit_value = n
        return self

    def build(self):
        sql = f"SELECT * FROM {self.table}"
        if self.conditions:
            sql += " WHERE " + " AND ".join(self.conditions)
        if self.order:
            sql += f" ORDER BY {self.order}"
        if self.limit_value is not None:
            sql += f" LIMIT {self.limit_value}"
        return sql

print(QueryBuilder("users").where("age > 18").where("active = 1")
      .order_by("name").limit(10).build())
