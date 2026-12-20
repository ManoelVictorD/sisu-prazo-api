# Rollback

API sem estado e demo estática: rollback e voltar o commit na main pelo
fluxo normal (revert com CI verde) ou republicar o Pages do commit anterior.
Dado errado não se corrige com rollback silencioso: corrige-se o JSON com
fonte nova, versão de dados nova e registro no changelog. Segredo
comprometido não volta: rotaciona (ver INCIDENT-RESPONSE).
