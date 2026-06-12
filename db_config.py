import mysql.connector

def get_database_connection():

    connection=mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="4U9C591CzfxSRNi.root",
        password="C1SMHz9xkddC2pfs",
        database="student_task_manager",
        port=4000
    )
    return connection


