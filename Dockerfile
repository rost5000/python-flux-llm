FROM python:3.12-trixie

RUN mkdir -p /usr/src/app
WORKDIR /usr/src/app




COPY . /usr/src/app

RUN python -m pip install --upgrade pip
RUN  pip install .

EXPOSE 8080

ENTRYPOINT ["python3"]

CMD ["-m", "llm_summarator"]