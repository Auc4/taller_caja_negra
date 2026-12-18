from math import ceil
from decimal import Decimal
from collections import deque

# Modelo didáctico, no código de la tienda. Parámetros explícitamente supuestos.
# 200000 destinatarios * 10% clic * 3 solicitudes / 600 s = 100 solicitudes/s.
# Se representa una cola FIFO a intervalos de 10 ms y un plazo de 2 s.
def load(rate, capacity, seconds=60):
    q=deque(); lat=[]; rejected=0; total=0; per_tick=capacity//100
    for tick in range(seconds*100+201):
        if tick < seconds*100:
            n=rate//100; total+=n; q.extend([tick]*n)
        while q and tick-q[0]>=200:
            q.popleft(); rejected+=1
        for _ in range(min(per_tick,len(q))):
            lat.append((tick-q.popleft()+1)/100)
    assert len(lat)+rejected==total
    return total, rejected, sorted(lat)[ceil(.95*len(lat))-1] if lat else None

print('R04 | Simulación FIFO; p95 de solicitudes atendidas, error=expiración de cola')
for rate,capacity in [(100,100),(500,100),(1000,100),(1000,1200)]:
    n,e,p=load(rate,capacity)
    print(f'entrada={rate}/s capacidad={capacity}/s: {n} solicitudes; {e} expiradas ({100*e/n:.2f}%); p95={p:.2f}s; criterio={"PASS" if p<2 and e/n<.01 else "FAIL"}')

# Simulación de pasarela. El modelo base representa fallos hipotéticos deliberados;
# el protegido implementa los controles que se desea comprobar.
class Gateway:
    def __init__(self, protected):
        self.protected=protected; self.charges=[]; self.processed=set()
    def pay(self, order_id, requested_amount, installments, approved=True):
        if not approved: return
        if self.protected:
            if installments not in (1,3,6,12): return
            if requested_amount != Decimal('100.00'): return
            if order_id in self.processed: return
        self.charges.append(requested_amount)
        self.processed.add(order_id)

def payment(case, protected):
    g=Gateway(protected); amount=Decimal('100.00')
    if case=='aprobado': g.pay('A',amount,3)
    elif case=='rechazado': g.pay('A',amount,3,False)
    elif case=='cuotas_invalidas': g.pay('A',amount,99)
    elif case=='monto_alterado': g.pay('A',Decimal('90.00'),3)
    elif case in ('reintento_timeout','doble_envio'):
        g.pay('A',amount,3); g.pay('A',amount,3)
    return len(g.charges),sum(g.charges,Decimal('0.00'))

print('\nR02 | Pasarela simulada, monto original $100')
for case,expected in [('aprobado',(1,100)),('rechazado',(0,0)),('cuotas_invalidas',(0,0)),('monto_alterado',(0,0)),('reintento_timeout',(1,100)),('doble_envio',(1,100))]:
    a=payment(case,False); b=payment(case,True)
    print(f'{case}: esperado={expected}; base={a[0]} cobro(s)/${a[1]} {"PASS" if a==expected else "FAIL"}; protegido={b[0]} cobro(s)/${b[1]} {"PASS" if b==expected else "FAIL"}')

# Simulación de envío: el modelo base usa la lista previa; el protegido consulta
# estado actual, conserva exclusión y bloquea cuando el estado no es verificable.
def send(snapshot, current, protected):
    return snapshot=='activo' if not protected else current=='activo'
print('\nR03 | Consentimiento simulado')
for name,snapshot,current,expected in [('activo','activo','activo',True),('baja_previa','baja','baja',False),('baja_antes_envio','activo','baja',False),('reimportado','activo','baja',False),('CRM_no_disponible','activo','desconocido',False),('sin_consentimiento','sin_consentimiento','sin_consentimiento',False)]:
    a=send(snapshot,current,False); b=send(snapshot,current,True)
    print(f'{name}: esperado={expected}; base={a} {"PASS" if a==expected else "FAIL"}; protegido={b} {"PASS" if b==expected else "FAIL"}')
