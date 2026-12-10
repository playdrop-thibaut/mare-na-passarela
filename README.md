# Maré na Passarela

Você tem 11 turnos para pegar uma carga no cais e entregá-la ao farol. A maré muda em cada turno válido. A passarela A abre na maré alta e a B abre na maré baixa. O painel mostra a maré do próximo turno para você decidir entre mover e esperar.

![Tela do jogo Maré na Passarela](capa.png)

## Como jogar

1. Instale o Python 3.10 ou mais recente.
2. Abra um terminal nesta pasta e instale a dependência com `python -m pip install -r requirements.txt`.
3. Rode `python main.py`. Em alguns sistemas o comando se chama `python3`.

As setas ou WASD movem o barco. Espaço gasta um turno sem mover, R reinicia e Esc fecha a janela. Um movimento barrado não gasta turno. A carga é recolhida ao entrar no cais.

## O código

`main.py` desenha o tabuleiro na janela da Power PPlay e lê um comando por tecla. `regras.py` separa as regras de movimento, maré e vitória da parte visual. Assim é possível testar as duas rotas sem abrir a janela.

Projeto independente da **Equipe PlayDrop**, com código e arte originais. O jogo pode ser baixado e jogado gratuitamente. A biblioteca Power PPlay foi disponibilizada sob licença MIT por [Kauã Neves e a equipe do projeto](https://github.com/Kronohdev/Power-PPlay). O aviso da biblioteca está em `PPlay/LICENSE`. Não é necessário instalar um pacote separado da Power PPlay.
