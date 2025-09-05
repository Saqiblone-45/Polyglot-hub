# from celery import Celery

# app = Celery(
#     'worker',
#     broker='redis://localhost:6379/0',  # or your broker URL
#     backend='redis://localhost:6379/0'
# )

# app.conf.update(
#     task_routes={
#         'tasks.add': {'queue': 'default'},
#     },
# )

# @app.task
# def add(x, y):
#     return x + y


from celery import Celery

app = Celery(
    'worker',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0'
)

@app.task
def test_task(x, y):
    return x + y
