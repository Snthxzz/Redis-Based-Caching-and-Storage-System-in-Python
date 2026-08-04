from redis import Redis
from .connection_options import connection_options

class RedisConnectionHandle:
    def __init__(self) -> None:
        self.___host = connection_options["HOST"]
        self.___port = connection_options["PORT"]
        self.___db = connection_options["DB"]
        self.___connection = None

    def connect(self) -> Redis:
        self.___connection = Redis(
            host=self.___host,
            port=self.___port,
            db=self.___db
        )
        return self.___connection

    def get_conn(self) -> Redis:
        return self.___connection