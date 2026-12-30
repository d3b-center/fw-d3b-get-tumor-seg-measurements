# Python 3.12 on Debian 13, pinned by digest
FROM python:3.12-slim-trixie@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76

ENV FLYWHEEL="/flywheel/v0"
WORKDIR ${FLYWHEEL}

COPY run.py manifest.json README.md requirements.txt $FLYWHEEL/
COPY fw_gear_functions ${FLYWHEEL}/fw_gear_functions 

# Install main deps
RUN pip3 install -r requirements.txt

# Configure entrypoint
RUN chmod a+x $FLYWHEEL/run.py
ENTRYPOINT ["python","/flywheel/v0/run.py"]
