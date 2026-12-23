# Python 3.12 on Debian 13, pinned by digest
FROM python:3.12-slim-trixie@sha256:d348349087e79cfc52b4a3eda389c62ff9cee8f71f01cafb9e0f4e3e7eb70c14

ENV FLYWHEEL="/flywheel/v0"
WORKDIR ${FLYWHEEL}

COPY run.py manifest.json README.md requirements.txt $FLYWHEEL/
COPY fw_gear_functions ${FLYWHEEL}/fw_gear_functions 

# Install main deps
RUN pip3 install -r requirements.txt

# Configure entrypoint
RUN chmod a+x $FLYWHEEL/run.py
ENTRYPOINT ["python","/flywheel/v0/run.py"]
