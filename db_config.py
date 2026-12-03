import mysql.connector

#database connection details
def get_database_connection():

    connection = mysql.connector.connect(
        host='gateway01.ap-southeast-1.prod.aws.tidbcloud.com',
        user='RozAZZqamPzDbnE.root',
        password='u8OTenfDklRxNVnS',
        database='student_task_manager',
        port=4000
    )
    return connection