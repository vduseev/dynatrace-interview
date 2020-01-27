FROM python:buster

RUN curl -sSL https://raw.githubusercontent.com/python-poetry/poetry/master/get-poetry.py | python

WORKDIR /app/
ADD pyproject.toml /app/
ADD poetry.lock /app/

ENV PATH="/root/.poetry/bin:${PATH}"
RUN poetry install

COPY . /app/
ENV IS_IN_DOCKER=yes

ENV FLASK_APP="/app/dynatrace_spacex/webapp.py"
EXPOSE 5000

CMD [ "poetry", "run", "flask", "run", "--host=0.0.0.0" ]