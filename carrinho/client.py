import grpc
import estoque_pb2
import estoque_pb2_grpc

def verificar_produto(produto_id: int):
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = estoque_pb2_grpc.EstoqueServiceStub(channel)
        response = stub.VerificarEstoque(
            estoque_pb2.ProdutoRequest(produto_id=produto_id)
        )
        return response

def listar_produtos():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = estoque_pb2_grpc.EstoqueServiceStub(channel)
        response = stub.ListarProdutos(estoque_pb2.Empty())
        return response.produtos

if __name__ == "__main__":
    print("🛒 Carrinho consultando Estoque via gRPC...\n")
    
    print("📦 Todos os produtos:")
    for p in listar_produtos():
        status = "✅" if p.disponivel else "❌"
        print(f"  {status} [{p.produto_id}] {p.nome} — {p.quantidade} unidades")
    
    print("\n🔍 Verificando produto 2:")
    p = verificar_produto(2)
    print(f"  {p.nome} — disponível: {p.disponivel}")