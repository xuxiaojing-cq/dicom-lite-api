from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # 数据库
    database_url: str = "postgresql+pg8000://dicom:dicom@localhost:5432/dicom"

    # 文件存储
    upload_dir: str = "/tmp/dicom-uploads"
    max_file_size_mb: int = 200

    # 应用
    app_name: str = "dicom-lite-api"
    debug: bool = False

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
