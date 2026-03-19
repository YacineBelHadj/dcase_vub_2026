from dynaconf import Dynaconf

settings = Dynaconf(
    envvar_prefix="DCASE",         # DCASE_TRAINING__BATCH_SIZE=64 overrides training.batch_size
    settings_files=["config/settings.toml", "config/.secrets.toml"],
    environments=True,             # enables [development] / [production] sections
    load_dotenv=True,              # reads .env for ENV_FOR_DYNACONF
    env_switcher="ENV_FOR_DYNACONF",
)
