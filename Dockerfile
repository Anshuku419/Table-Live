# base image
FROM python:3.9

# set working directory
WORKDIR /app

# copy requirements file
COPY requirements.txt .

# install dependencies
RUN pip install -r requirements.txt

# copy source code
COPY . /app

# expose port
EXPOSE 5000

# run the application
CMD ["python", "./app.py"]