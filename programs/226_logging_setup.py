import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("demo")

log.debug("hidden because the level is INFO")
log.info("starting up")
log.warning("disk space is low")
try:
    1 / 0
except ZeroDivisionError:
    log.exception("something went wrong")
