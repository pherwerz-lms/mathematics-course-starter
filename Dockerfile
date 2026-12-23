# The notebook of the course: JupyterLab with NumPy, pandas, Matplotlib and scikit-learn.
# Built by "docker compose up" from compose.yaml in this folder.
FROM python:3.13-slim
LABEL org.opencontainers.image.description="Pherwerz notebook image 2: JupyterLab with numpy, pandas, matplotlib and scikit-learn"
COPY requirements.txt /tmp/requirements.txt
RUN python -m pip install --no-cache-dir --disable-pip-version-check --root-user-action=ignore -r /tmp/requirements.txt \
 && jupyter labextension disable "@jupyterlab/apputils-extension:announcements" \
 && useradd --create-home --uid 1000 learner \
 && mkdir /course && chmod 777 /home/learner /course
ENV HOME=/home/learner MPLCONFIGDIR=/home/learner/.matplotlib PYTHONDONTWRITEBYTECODE=1
# Matplotlib makes its list of fonts here, once. Otherwise the first chart after each start waits for it and prints a notice.
RUN mkdir -p $MPLCONFIGDIR && python -c "import matplotlib.font_manager" && chmod -R a+rwX /home/learner
USER 1000
WORKDIR /course
EXPOSE 8888
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--ServerApp.root_dir=/course"]
