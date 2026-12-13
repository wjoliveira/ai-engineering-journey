Fechando a primeira semana de um plano estruturado de estudos em Engenharia de Software com IA (~1h/dia). Decidi fazer isso do jeito menos glamoroso: voltando aos fundamentos, sem pular etapas.

Para sair da teoria em Python e Orientação a Objetos, em vez de estudar com exemplos genéricos de "Cachorro" e "Gato", construí o núcleo de um inventário de equipamentos de rede — trazendo minha bagagem de telecom para o código.

Apliquei encapsulamento (@property), validação de IP com ipaddress, composição entre classes, exceções customizadas, StrEnum e @dataclass.

O melhor aprendizado da semana veio de um bug bobo: em um teste, digitei "inactivate" em vez de "inactive". O Python não reclamou, o código rodou e a regra de negócio simplesmente não disparou. Foi aí que o uso de StrEnum deixou de ser "teoria bonita" e fez total sentido na prática. Mais importante do que o código rodar foi entender por que cada peça existe.

Na próxima semana, o foco será cobrir esse domínio com testes automatizados usando pytest.

Repositório aberto para quem quiser acompanhar ou dar feedback:
https://github.com/wjoliveira/ai-engineering-journey/tree/main/phase-00-foundations/inventory-api

#Python #EngenhariaDeSoftware #AIEngineering #Telecom