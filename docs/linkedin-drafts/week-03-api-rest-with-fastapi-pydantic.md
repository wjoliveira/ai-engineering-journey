Semana 3 concluída na jornada de Engenharia de IA / Software: do domínio puro à API REST com FastAPI 🚀

Nas duas primeiras semanas, construí o núcleo de um inventário de equipamentos de rede em Python puro (POO, regras de negócio, exceções customizadas e 100% de cobertura de testes).

Nesta semana, expus esse domínio via REST API sem acoplar a lógica de negócio ao framework web:

FastAPI + Pydantic: contratos de entrada/saída (schemas.py) desacoplados das entidades de domínio (models.py).

CRUD completo: criação, listagem com filtro por status, resumo do inventário, transições de ciclo de vida (PATCH) e remoção (DELETE).

Exception Handlers globais: mapeando exceções de domínio (DeviceNotFoundError, DuplicateDeviceError, ValueError) para os códigos HTTP corretos (404, 409, 422) sem poluir as rotas com try/except.

Qualidade: 40 testes automatizados (unitários + integração com TestClient), 100% de cobertura em todo o src/ e lint/formatação zerados com ruff.

Próximo passo: evoluir a arquitetura com persistência real e containerização.

Repositório no GitHub: [https://github.com/wjoliveira/ai-engineering-journey/tree/main/phase-00-foundations/inventory-api]

#Python #FastAPI #Pydantic #CleanArchitecture #Pytest #SoftwareEngineering #AIEngineering