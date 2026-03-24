import json
from http.server import BaseHTTPRequestHandler, HTTPServer
import database

# Inicializar base de datos
try:
    database.init_db()
except Exception as e:
    print(f"Error inicializando bd: {e}")

class RequestHandler(BaseHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        if self.path == '/api/products':
            try:
                products = database.get_products()
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(products).encode('utf-8'))
            except Exception as e:
                self.send_response(500)
                self.end_headers()
                self.wfile.write(json.dumps({'error': str(e)}).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path == '/api/orders':
            content_length = int(self.headers.get('Content-Length', 0))
            if content_length == 0:
                self.send_response(400)
                self.end_headers()
                return

            post_data = self.rfile.read(content_length)
            order_data = json.loads(post_data.decode('utf-8'))
            
            # { customer_name, customer_email, total_price, items: [{product_id, quantity}] }
            order_id = database.create_order(
                order_data.get('customer_name', 'Invitado'),
                order_data.get('customer_email', 'invitado@sephora.com'),
                order_data.get('total_price', 0.0),
                order_data.get('items', [])
            )
            
            self.send_response(201)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'status': 'success', 'order_id': order_id}).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

def run(server_class=HTTPServer, handler_class=RequestHandler, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f'➜ Servidor local corriendo en: http://localhost:{port}')
    print(f'➜ API de productos: http://localhost:{port}/api/products')
    print('Presiona Ctrl+C para detener')
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nApagando servidor...')
    except Exception as e:
        print(f"Error en servidor: {e}")
    httpd.server_close()

if __name__ == '__main__':
    run()
