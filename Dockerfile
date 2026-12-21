FROM python:3.12-slim
LABEL org.opencontainers.image.source="https://github.com/kirasvetenko/sistema-kontrolya-versiy"
WORKDIR /app
COPY textstat.py .
USER 65534:65534
ENTRYPOINT ["python", "/app/textstat.py"]
CMD ["-"]
