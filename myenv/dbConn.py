import psycopg2 as p


def Connection():
    try:
        conn = p.connect(
                    dbname = "studentManagement",
                    user = "postgres",
                    host = "localhost",
                    password = "Kmna@12345",
                    port = "5432"
                )
        return conn;

    except Exception as e:
        print("Some Error Occurred", e)
        return None;

