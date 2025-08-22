# Demo API

A FastAPI-based backend service.

## Development

### Local run

```shell
PYTHONPATH=$PWD python app/main.py
```

### Migrations

Full documentation is here: https://alembic.sqlalchemy.org/en/latest/tutorial.html

Some helpful commands:

1. To create a new migration (this is required after changing models):

    ```
    alembic revision --autogenerate -m "<changes in a nutshell>"
    ```

1. To apply migrations:

    ```
    alembic upgrade head
    ```

1. To connect to the database (it uses your .env file to determine the target dsn):

    ```
    python app/dbshell.py
    ```

### Module structure

- **models** - sqlalchemy objects that describe database entities
- **schemas** - API input/output objects = data contracts
- **routes** - controllers that API and DB = endpoint contracts
- **service** - business logic of module

### Database models

All models must be declared in `app.modules.<module_name>.models.py` files.

Alembic automatically imports all models using the template specified above.

### Routers

All routers must be declared in `app.modules.<module_name>.routes.py` files and must have called `router`.

Main router automatically imports and includes all inner routers using the template specified above.

## License

This project is licensed under the MIT License.
