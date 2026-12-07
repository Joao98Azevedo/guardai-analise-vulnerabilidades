# Fundamentos de Cibersegurança

## Conceitos Essenciais
- **Vulnerabilidade:** fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada por uma ameaça.
- **Ameaça:** qualquer circunstância, evento ou agente (humano, técnico ou ambiental) com potencial para explorar uma vulnerabilidade e causar dano.
- **Risco:** a combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que esse evento pode causar ao negócio ou ao sistema.

## Tríade CID (Confidencialidade, Integridade e Disponibilidade)
- **Confidencialidade:** garantir que a informação seja acessada apenas por pessoas, serviços ou processos autorizados.
- **Integridade:** assegurar que os dados e sistemas permaneçam exatos, completos e livres de alterações não autorizadas ou indevidas.
- **Disponibilidade:** garantir que sistemas, serviços e dados estejam acessíveis e operacionais quando necessários para usuários e operações legítimas.

## Boas Práticas Defensivas
- **Consultas parametrizadas:** nunca concatenar entradas do usuário diretamente em comandos SQL; separar dados de instruções.
- **Princípio do menor privilégio:** conceder apenas as permissões estritamente necessárias para usuários, serviços e processos.
- **Gestão de segredos:** armazenar credenciais, chaves de API e tokens em variáveis de ambiente ou cofres seguros, nunca hardcoded no código.
- **Defesa em profundidade:** combinar controles preventivos, detectivos e corretivos (validação de entrada, firewall, logs, backups e atualizações).
- **Validação após correção:** testar novamente após aplicar a mitigação para confirmar que o vetor de falha foi eliminado sem comprometer o funcionamento esperado.
