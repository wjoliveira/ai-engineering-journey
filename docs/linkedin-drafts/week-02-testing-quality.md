Fechando a segunda semana da minha jornada em Engenharia de Software com IA (~1h/dia).

Na semana passada, testei o domínio do inventário de equipamentos de rede rodando o script no terminal e conferindo a saída no olho. Nesta semana, o foco foi profissionalizar a base com testes automatizados e qualidade de código.

O que entrou no projeto:
• Configuração do ambiente com pyproject.toml
• 31 testes unitários com pytest cobrindo caminho feliz, validações (pytest.raises), testes parametrizados (@pytest.mark.parametrize) e fixtures isoladas
• Casos de borda como suporte a IPv6, alteração de atributos pós-criação e inventário vazio
• 100% de cobertura de código medida com pytest-cov
• Linting e formatação padronizados com ruff

O momento em que tudo fez sentido veio na prática: ao quebrar uma f-string longa em duas linhas para passar no ruff, deixei escapar um espaço em branco sem perceber. Em 0.24s, a suíte de testes acusou a regressão antes mesmo do commit. É aí que testes automatizados deixam de ser "burocracia" e viram rede de segurança.

Próximo passo: evoluir esse domínio para uma API REST com FastAPI e Pydantic.

Código e documentação atualizados no GitHub:
https://github.com/wjoliveira/ai-engineering-journey/tree/main/phase-00-foundations/inventory-api

#Python #Pytest #EngenhariaDeSoftware #AIEngineering #CleanCode