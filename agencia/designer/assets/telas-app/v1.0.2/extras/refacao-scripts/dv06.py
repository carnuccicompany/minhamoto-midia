import sys; sys.path.insert(0, '/home/claude/refazer/final/_scripts')
from dvlib_t import *
preparar_crops()
def compara():
    def cart(x, titulo, linhas, destaque):
        cor = AZ if destaque else NV
        borda = f"border:2px solid {AZ};" if destaque else "border:1px solid rgba(11,42,102,.12);"
        risco = f"<div style='height:10px;width:90px;border-radius:6px;background:{LI};margin-bottom:24px'></div>" if destaque else "<div style='height:10px;margin-bottom:24px'></div>"
        ls = ''.join(f"<div style='font-size:30px;line-height:1.36;color:rgba(11,42,102,.8);padding:24px 0;border-top:1px solid rgba(11,42,102,.1)'>{l}</div>" for l in linhas)
        return (f"<div style='position:absolute;left:{x}px;top:560px;width:441px;height:480px;background:#fff;border-radius:28px;padding:38px 36px;{borda}"
                f"box-shadow:0 24px 60px rgba(10,43,112,.12)'>{risco}<div style='font-weight:800;font-size:37px;color:{cor};letter-spacing:-.8px;margin-bottom:16px'>{titulo}</div>{ls}</div>")
    return 'branco', (f"<div class='t' style='left:60px;right:60px;top:150px;text-align:center;font-size:68px'>{tt('Compare|como funciona', 'o plano de <m>revisão.</m>')}</div>"
            f"<div class='p' style='left:160px;right:160px;top:405px;text-align:center'>Veja a diferença entre configurar lembretes por conta própria e usar um perfil de moto.</div>"
            + cart(80, 'Lembretes manuais', ['Você escolhe cada serviço.', 'Você informa os intervalos em km ou meses.'], False)
            + cart(559, 'No MinhaMoto', ['Você seleciona a moto no catálogo.', 'Consulta os cuidados e os intervalos do perfil.'], True))
gerar('DV06', [
 icone('Seu app considera', 'o modelo da|sua <m>moto?</m>', 'Conheça o MinhaMoto e veja como ele organiza revisões, especificações e registros.'),
 compara(),
 capa_e('Consulte os cuidados', 'do modelo|<m>cadastrado.</m>', 'Abra cada item para ver a última realização e o próximo prazo previsto para o seu modelo.', 'bk-x7-fluido.png'),
 fone_esq('Veja|especificações', 'da sua|<m>própria moto.</m>', 'Consulte óleo, fluidos, pneus e outros dados reunidos no perfil do modelo.', 't3-conheca-freios.png'),
 fone_topo('Guarde também os serviços', 'e as cópias dos <m>documentos.</m>', 'Mantenha registros de manutenção e arquivos organizados na moto correspondente.', 'c:d-mid2', fs=58),
 funcoes('Com o MinhaMoto, você também consulta os cuidados do manual, os sinais de problema e o consumo.', ['Cuidados','Sinais','Consumo'], 'c:k-2'),
 final()])
