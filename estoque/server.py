import grpc
from concurrent import futures
import estoque_pb2
import estoque_pb2_grpc

# Banco de dados simulado
PRODUTOS = {
    1: {"nome": "Teclado Mecânico", "quantidade": 15},
    2: {"nome": "Mouse Gamer", "quantidade": 0},
    3: {"nome": "Monitor 27'", "quantidade": 8},
    4: {"nome": "Headset", "quantidade": 23},
    5: {"nome": "Webcam HD", "quantidade": 2},
}

class EstoqueServicer(estoque_pb2_grpc.EstoqueServiceServicer):
    
    def VerificarEstoque(self, request, context):
        produto = PRODUTOS.get(request.produto_id)
        if not produto:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Produto não encontrado")
            return estoque_pb2.EstoqueResponse()
        
        return estoque_pb2.EstoqueResponse(
            produto_id=request.produto_id,
            nome=produto["nome"],
            disponivel=produto["quantidade"] > 0,
            quantidade=produto["quantidade"]
        )
    
    def ListarProdutos(self, request, context):
        produtos = [
            estoque_pb2.EstoqueResponse(
                produto_id=pid,
                nome=p["nome"],
                disponivel=p["quantidade"] > 0,
                quantidade=p["quantidade"]
            )
            for pid, p in PRODUTOS.items()
        ]
        return estoque_pb2.ListaProdutosResponse(produtos=produtos)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    estoque_pb2_grpc.add_EstoqueServiceServicer_to_server(EstoqueServicer(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("🏪 Serviço de Estoque rodando na porta 50051...")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()