class UserException(BaseException):
    pass


class User:
    def __init__(self, id):
        self.id = id
        self.user_data = {}

    def load_data(self, *args, headers=[]) -> dict:
        """Для каждого пользователя функция хранит его данные в реальном времени,
        чтобы не доставать их из базы данных каждый раз"""

        if not headers:
            user_args = list(map(str, [x for x in range(len(headers))]))
        else:
            user_args = headers.copy()
        if len(user_args) != len(args):
            raise UserException('Количество аргументов и их заголовков не совпадает')

        for header, arg in zip(user_args, args):
            self.user_data[header] = arg
        return self.user_data