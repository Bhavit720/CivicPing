from repositories.authRepository import AuthRepository
class AuthService():
    def __init__(self,repository:AuthRepository = AuthRepository()):
        self.repo = repository