from datetime import datetime
from models.connections.redis_connection import RedisConnectionHandle
from models.redis_repository import RedisRepository

redis_conn = RedisConnectionHandle().connect()
redis_repository = RedisRepository(redis_conn)

# redis_repository.insert('suposta_chave','suposto_valor_1')
# value = redis_repository.get('suposta_chave')
# print(value)

# redis_repository.insert_hash("suposto_Hash", "campo_1", "valor_1")
# val = redis_repository.get_hash("suposto_Hash", "campo_1")
# print(val)

# redis_repository.insert_ex('chave_com_ex', 'vai_expirar', 30)

data_atual = datetime.now()
data_formatada = data_atual.strftime('%Y-%m-%d')
print(data_formatada)

redis_repository.insert_hash_ex(data_formatada, "banana", 3.12, 40)
redis_repository.insert_hash(data_formatada, "abacate", 4.10,)
redis_repository.insert_hash(data_formatada, "uva", 10.10,)
