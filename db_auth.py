import os
import sys


def get_db_path():
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
        source_db = os.path.join(base_path, 'demo2.db')
        target_db = os.path.join(os.getcwd(), 'demo2.db')

        if not os.path.exists(target_db):
            import shutil
            shutil.copyfile(source_db, target_db)
        return target_db
    else:
        base_path = os.path.dirname(__file__)
    return os.path.join(base_path, 'demo2.db')
