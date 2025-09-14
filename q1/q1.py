import mysql.connector

def get_connection():
    
    return mysql.connector.connect(
        host="localhost",
        user="root",          
        password="astro@9838",
        database="employees"
    )

def fetch_large_query(query, batch_size=10):
    """
    Generator function to fetch records in batches
    without loading everything into memory.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(query)
    while True:
        rows = cursor.fetchmany(batch_size)   # fetch small chunk
        if not rows:
            break
        for row in rows:
            yield row  # yield one row at a time

    cursor.close()
    conn.close()


if __name__ == "__main__":
    sql = "SELECT emp_no, first_name, last_name, hire_date FROM employees"

    for record in fetch_large_query(sql, batch_size=5):
        print(record)
