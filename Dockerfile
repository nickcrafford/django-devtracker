FROM python:3.12
ENV PYTHONUNBUFFERED=1

RUN apt-get update -y \
    && apt-get install -y --no-install-recommends locales wait-for-it \
    && sed -i 's/^# \(en_CA.UTF-8 UTF-8\)/\1/' /etc/locale.gen \
    && locale-gen \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir /code/
WORKDIR /code
ADD . /code/

RUN pip3 install --upgrade pip \
    && pip3 install -r /code/requirements.txt \
    && python3 manage.py collectstatic --noinput \
    && chmod +x /code/bin/web

CMD ["/code/bin/web"]
