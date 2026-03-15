from abc import ABC, abstractmethod
from datetime import datetime


# -------------------------
# HISTORICO
# -------------------------
class Historico:
    def __init__(self):
        self.transacoes = []

    def adicionar_transacao(self, transacao):
        self.transacoes.append({
            "tipo": transacao.__class__.__name__,
            "valor": transacao.valor,
            "data": datetime.now()
        })


# -------------------------
# CONTA
# -------------------------
class Conta:
    def __init__(self, numero, cliente):
        self.saldo = 0.0
        self.numero = numero
        self.agencia = "0001"
        self.cliente = cliente
        self.historico = Historico()

    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(numero, cliente)

    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente.")
            return False

        self.saldo -= valor
        print("Saque realizado.")
        return True

    def depositar(self, valor):
        self.saldo += valor
        print("Depósito realizado.")
        return True


# -------------------------
# CONTA CORRENTE
# -------------------------
class ContaCorrente(Conta):
    def __init__(self, numero, cliente, limite=500, limite_saques=3):
        super().__init__(numero, cliente)
        self.limite = limite
        self.limite_saques = limite_saques


# -------------------------
# INTERFACE TRANSACAO
# -------------------------
class Transacao(ABC):

    @abstractmethod
    def registrar(self, conta):
        pass


# -------------------------
# DEPOSITO
# -------------------------
class Deposito(Transacao):
    def __init__(self, valor):
        self.valor = valor

    def registrar(self, conta):
        sucesso = conta.depositar(self.valor)

        if sucesso:
            conta.historico.adicionar_transacao(self)


# -------------------------
# SAQUE
# -------------------------
class Saque(Transacao):
    def __init__(self, valor):
        self.valor = valor

    def registrar(self, conta):
        sucesso = conta.sacar(self.valor)

        if sucesso:
            conta.historico.adicionar_transacao(self)


# -------------------------
# CLIENTE
# -------------------------
class Cliente:
    def __init__(self, endereco):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self.contas.append(conta)


# -------------------------
# PESSOA FISICA
# -------------------------
class PessoaFisica(Cliente):
    def __init__(self, nome, cpf, data_nascimento, endereco):
        super().__init__(endereco)
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento


# -------------------------
cliente = PessoaFisica(
    nome="Rafael",
    cpf="12345678900",
    data_nascimento="01-01-1990",
    endereco="Rua A"
)

conta = ContaCorrente.nova_conta(cliente, 1)

cliente.adicionar_conta(conta)

deposito = Deposito(1000)
cliente.realizar_transacao(conta, deposito)

saque = Saque(200)
cliente.realizar_transacao(conta, saque)

print(conta.saldo)