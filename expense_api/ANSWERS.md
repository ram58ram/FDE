1. Pydantic checks that the submitted data has the expected fields and types; the employee field can be omitted and default to None.
   The chef applies the business rule that an expense without an employee is INVALID.

2. The database connection, repository queries, and database setup/seed code would need to change, along with the driver and possibly SQL syntax.
   The API, Pydantic models, approval rules, and CSV/JSON processing would generally stay the same.

3. `%s` with a tuple sends the id as a parameter, so the database driver handles its value safely and treats it as data.
   Putting it into an f-string mixes data into SQL and can allow SQL injection or cause quoting and type errors.