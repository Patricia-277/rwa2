from flask import g, current_app;
import pymysql;

def get_db_connection():
    if( 'db_connection' not in g ):
        g.db_connection = pymysql.connect(
            host=current_app.config['DATABASE_HOST'],
            user=current_app.config['DATABASE_USER'],
            password=current_app.config['DATABASE_PASS'],
            database=current_app.config['DATABASE_DB'],
            cursorclass=pymysql.cursors.DictCursor
        );

    return g.db_connection;


def close_db( error ):
    db = g.pop( 'db_connection', None );
    if( db is not None ):
        db.close();
