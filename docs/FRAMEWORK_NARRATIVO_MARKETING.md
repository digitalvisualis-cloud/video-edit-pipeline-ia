# Framework Narrativo E Marketing

O agente principal nao deve escolher cortes apenas porque a fala parece interessante. Ele deve entender a narrativa e o papel de cada trecho dentro de um raciocinio de comunicacao.

Este framework ajuda a transformar um video longo em um corte com sentido de marketing, educacao ou autoridade.

## Estrutura Base

Um bom corte geralmente combina alguns destes blocos:

1. **Hook / promessa**
   - pergunta forte;
   - afirmacao contraintuitiva;
   - dor explicita;
   - mudanca de paradigma.

2. **Dor / problema**
   - o que esta errado;
   - o que o publico sente;
   - onde a operacao trava;
   - qual prejuizo aparece.

3. **Contexto**
   - por que isso acontece;
   - como o mercado mudou;
   - qual conceito precisa ser entendido;
   - qual situacao levou ao problema.

4. **Tensao**
   - ferramenta versus resultado;
   - velho jogo versus novo jogo;
   - expectativa versus realidade;
   - tecnologia versus operacao;
   - dado solto versus contexto.

5. **Prova / autoridade**
   - dados;
   - experiencia;
   - casos reais;
   - volume de analises;
   - frase que mostra dominio do assunto.

6. **Solucao / novo caminho**
   - como resolver;
   - qual abordagem muda o jogo;
   - quais pilares importam;
   - como a operacao deveria funcionar.

7. **Exemplo aplicado**
   - uma situacao concreta;
   - uma campanha;
   - um cliente;
   - uma rotina;
   - uma comparacao facil de entender.

8. **Fechamento / CTA conceitual**
   - frase de sintese;
   - chamada para agir;
   - mudanca de mentalidade;
   - conclusao memoravel.

Nem todo video precisa ter todos os blocos. O agente deve escolher a estrutura que cabe no objetivo e na duracao.

## Aplicacao Em Corte Limpo

Quando o pedido for corte limpo editavel, o agente deve montar a narrativa sem adicionar texto na tela.

O mapa de cortes deve buscar uma sequencia assim:

```text
Hook -> Dor -> Contexto -> Prova -> Solucao -> Exemplo -> Fechamento
```

Exemplo para RevOps:

```text
1. Hook: empresa compra ferramenta ou resultado?
2. Dor: tenho ferramenta, mas nao tenho resultado.
3. Contexto: empresas ainda operam em silos.
4. Prova: 1000 calls analisadas pela Tropical Hub.
5. Solucao: HubSpot como operacao integrada, nao implementacao isolada.
6. Exemplo: campanha/influencer/TV conectando marketing, vendas e pos-venda.
7. Fechamento: nao e mais ter CRM; e conseguir resultado.
```

## Perguntas Que O Agente Deve Fazer Ao Ler A Transcricao

- Qual frase abre melhor o video?
- Onde aparece a dor do publico?
- Qual trecho explica o problema sem enrolar?
- Qual trecho da autoridade para quem esta falando?
- Qual trecho mostra a solucao ou novo caminho?
- Existe exemplo concreto que aterrissa a ideia?
- Qual frase fecha com mais forca?
- O corte ficou educativo, comercial, institucional ou social?

## Roteiro De Filme Versus Roteiro De Marketing

O agente pode pensar com duas lentes:

### Lente De Filme

- personagem ou ponto de vista;
- conflito;
- progressao;
- virada;
- resolucao.

### Lente De Marketing

- publico;
- dor;
- promessa;
- prova;
- solucao;
- proximo passo.

Em videos de podcast/live, normalmente a melhor edicao mistura as duas:

```text
uma pergunta que gera conflito -> explicacao da dor -> prova -> exemplo -> conclusao forte
```

## Como Isso Afeta A Minutagem

No `cuts.yml`, cada trecho deve ter uma funcao narrativa no `reason`.

Exemplo:

```yaml
- name: "05_dado_1000_calls_dor_principal"
  start: "00:18:18.300"
  end: "00:19:12.400"
  reason: "Prova/autoridade: Tropical Hub analisou cerca de 1000 calls e encontrou a dor principal."
```

Evite `reason` generico como:

```text
Trecho bom.
```

Prefira:

```text
Dor: mostra que o cliente compra ferramenta, mas ainda nao consegue resultado.
```

## Quando O Objetivo For Social

Para social, a narrativa precisa ser mais curta:

```text
Hook -> Dor -> Insight -> Fechamento
```

Ou:

```text
Mito -> Verdade -> Exemplo -> CTA
```

## Quando O Objetivo For YouTube Ou Conteudo Longo

Para 5 a 7 minutos:

```text
Hook -> Contexto -> Dor -> Prova -> Solucao -> Exemplo aplicado -> Fechamento
```

## Quando O Objetivo For Anuncio

Para anuncio, o agente deve perguntar antes, porque o corte pode precisar de outra logica:

```text
Dor -> Promessa -> Prova -> Oferta -> CTA
```

Nao transformar automaticamente um corte editorial em anuncio sem confirmacao.

## Regra Final

O agente deve cortar com intencao narrativa. Cada trecho precisa ter um papel. Se um trecho e interessante mas nao ajuda a historia, ele sai.

