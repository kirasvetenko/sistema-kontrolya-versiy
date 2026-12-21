FROM python:3.12-slim
WORKDIR /app
COPY textstat.py .
USER 65534:65534
ENTRYPOINT ["python", "/app/textstat.py"]
CMD ["-"]
