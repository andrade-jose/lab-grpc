# Lab 3: Microsserviços e Comunicação Binária

Sistema de microsserviços com comunicação de alta performance usando gRPC e Protocol Buffers.

## Arquitetura
[Browser] → HTTP → [Next.js BFF] → gRPC → [Serviço Estoque]

## Tecnologias
- **gRPC** — comunicação binária entre serviços
- **Protocol Buffers** — serialização de dados e contrato entre serviços
- **Next.js (BFF)** — Backend for Frontend expondo API HTTP
- **Python** — serviço de Estoque
- **Node.js v24** — BFF em Next.js

## Como rodar

### 1. Gera o código a partir do contrato
```bash
conda activate lab-grpc
cd lab-grpc
python -m grpc_tools.protoc \
  -I./proto \
  --python_out=./estoque \
  --grpc_python_out=./estoque \
  ./proto/estoque.proto
```

### 2. Sobe o serviço de Estoque
```bash
cd estoque
python server.py
```

### 3. Testa via cliente Python
```bash
cd carrinho
python client.py
```

### 4. Sobe o BFF
```bash
cd bff
npm install
npm run dev
```

### 5. Acessa a API
http://localhost:3000/api/produtos

## Estrutura
lab-grpc/
├── proto/
│   └── estoque.proto        # Contrato gRPC
├── estoque/
│   ├── server.py            # Serviço de Estoque
│   ├── estoque_pb2.py       # Gerado automaticamente
│   └── estoque_pb2_grpc.py  # Gerado automaticamente
├── carrinho/
│   └── client.py            # Cliente gRPC
└── bff/
└── app/api/produtos/
└── route.ts         # API HTTP → gRPC