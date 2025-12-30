from typing import List
from pydantic import BaseModel, Field


class ResultsSearch(BaseModel):
    url: str = Field(description="URL da página encontrada")
    title: str = Field(description="Título da página")
    description: str = Field(description="Resumo ou descrição do conteúdo da página")


class ResultsSearchList(BaseModel):
    results: List[ResultsSearch] = Field(
        description="Lista de resultados retornados pela busca na web"
    )