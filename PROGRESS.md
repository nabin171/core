# Progress

## Finished

- **Lesson 0 (partly):** tools checked, request -> urls -> view -> model -> response explained.
  JSON, GET/POST and status codes still to teach (planned for Lesson 5).
- **Lesson 1:** venv with Python 3.13, Django 6.1 and DRF installed, `config` project,
  five apps created and registered. `manage.py check` passes.

## To review (questions and exercise were skipped)

- Project vs app
- How a friend sets up the project without the `venv` folder
- Why the code that reduces stock belongs in `inventory`, not `billing`
- Exercise: remove a comma in `INSTALLED_APPS`, read the error, fix it

## What I already know

- What a model is
- The difference between `makemigrations` and `migrate`

## Notes

- Nothing is committed for the new project yet: `SECRET_KEY` must move to `.env` first.
- Do not run `migrate` before the custom User model exists (Lesson 3).
- `.gitignore` has `.env.*`, which also ignores `.env.example`. Fix this in Lesson 2.

## Next

- **Lesson 2:** database and secrets. Step 1 is `.env` and django-environ.
