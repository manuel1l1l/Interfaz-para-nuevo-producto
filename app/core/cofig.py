from pydantic import Field  
from pydantic_settings import BaseSettings,SettingsConfigDict

class Config(BaseSettings):

    prueba1:str= Field(default="valor por defecto",alias="PRUEBA1")
    prueba2:int= Field(default=123,alias="PRUEBA2")
    supabase_url:str= Field(default="",alias="SUPABASE_URL")
    supabase_key:str= Field(default="",alias="SUPABASE_KEY")
    supabase_schema:str= Field(default="public",alias="SUPABASE_SCHEMA")
    supabase_table:str= Field(default="products",alias="SUPABASE_TABLE")
    allow_origins:list= Field(default=[],alias="ALLOWED_ORIGINS")
    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8",
        extra = "ignore",
        
    )
config=Config()
