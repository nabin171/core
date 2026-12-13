# Progress

## Finished

- **Lesson 0 (partly):** tools checked, request -> urls -> view -> model -> response explained.
  JSON, GET/POST and status codes still to teach (planned for Lesson 5).
- **Lesson 1:** venv with Python 3.13, Django 6.1 and DRF installed, `config` project,
  five apps created and registered.
- **Lesson 2:** `.env` with django-environ, PostgreSQL 16 in Docker (port 5435),
  Django connected to it, `.env.example` committed.

## What I found difficult

- Files not saved before running a command (check for the dot on the VS Code tab)
- Reading long errors: start at the last line
- Why the custom User model must exist before the first `migrate`

## To review

- Project vs app
- How a friend sets up the project without the `venv` folder
- Why the code that reduces stock belongs in `inventory`, not `billing`
- Exercise from Lesson 1: remove a comma in `INSTALLED_APPS`, read the error, fix it
- Exercise from Lesson 2: stop the database, read the connection error, start it again

## What I already know

- What a model is
- The difference between `makemigrations` and `migrate`
- Docker volumes keep the data when a container is deleted

## Notes

- Do not run `migrate` before the custom User model exists (Lesson 3).
- `.env.example` is missing the `DEBUG` line.

## Next

- **Lesson 3:** first models. Step 1 is `Branch`, then `User` and the first migration.
