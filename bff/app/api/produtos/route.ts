import * as grpc from "@grpc/grpc-js";
import * as protoLoader from "@grpc/proto-loader";
import path from "path";

const PROTO_PATH = path.join(process.cwd(), "../proto/estoque.proto");

const packageDef = protoLoader.loadSync(PROTO_PATH, {
  keepCase: true,
  longs: String,
  enums: String,
  defaults: true,
  oneofs: true,
});

const proto = grpc.loadPackageDefinition(packageDef) as any;

function getEstoqueClient() {
  return new proto.estoque.EstoqueService(
    "localhost:50051",
    grpc.credentials.createInsecure()
  );
}

export async function GET() {
  return new Promise((resolve) => {
    const client = getEstoqueClient();
    client.ListarProdutos({}, (err: any, response: any) => {
      if (err) {
        resolve(Response.json({ error: err.message }, { status: 500 }));
        return;
      }
      resolve(Response.json(response.produtos));
    });
  });
}