/* CINE JOGA 5 · TORNEIO 2027 × ARDOS — CONFIGURAÇÃO
 * Tudo o que está aqui é público: nada de chave, senha, token ou endereço interno.
 * O que estiver como null está PENDENTE de decisão e aparece assim na tela.
 */
window.LOJA = window.LOJA || {};
window.LOJA.config = Object.freeze({
  versao: 'v0.2.0',
  ambiente: 'TESTE',                 // TESTE: nada é enviado nem cobrado
  dataVersao: '16/12/2026',

  // Pagamento dividido: regra herdada da Loja Everest (decisão de Victor, 26/11/2026). Para o Joga 5: PENDENTE de confirmação
  maxLinksPorCobranca: 3,            // até 3 cartões/links por cobrança
  valorMinimoPorLinkCentavos: 100,   // R$ 1,00 — mínimo real depende do meio de pagamento: PENDENTE
  parcelasMaximasCartao: null,       // PENDENTE (o Clube Curitibano usa até 6x; não vale para este cliente sem decisão)

  // Produtos em desenvolvimento podem ser comprados só na versão de teste (para validar pedidos).
  vendaEmDesenvolvimentoNoTeste: true,
  mensagens: {
    emDesenvolvimento: 'Produto em desenvolvimento',
    emDesenvolvimentoDetalhe: 'Em breve, descrições e valores atualizados.',
    indisponivel: 'Produto sem estoque ou fora do catálogo'
  },

  // Simulação: preços ainda não definidos. Valor fictício, só para testar a divisão.
  precoSimulacaoCentavos: 10000,     // R$ 100,00 por item — FICTÍCIO

  // Entrega dos jogos de camisa: PENDENTE (local, data e forma combinados com a organização do torneio)
  entrega: { local: null, data: null, horario: null },

  // Rascunho do carrinho no navegador
  rascunhoHoras: 72,                 // carrinho e preenchimentos guardados no navegador por 3 dias (renovado a cada alteração)

  // Contatos ARDOS [ARQUIVO: rodapé do Portal Champions ARDOS, composer/footer.html]
  ardos: {
    whatsappTexto: '(41) 99765-0283',
    whatsappUrl: 'https://api.whatsapp.com/send?phone=5541997650283',
    telefoneTexto: '(41) 3349-8356',
    telefoneUrl: 'tel:+554133498356',
    email: 'contato@ardos.com.br',
    site: 'https://www.ardos.com.br/'
  },
  // Canais do Joga 5 (site, Instagram): PENDENTES; não entram até a organização informar
  joga5: { site: null },

  // Grade de referência ARDOS [ARQUIVO: vocabulário de grade do Extrator Mestre V005.4]
  // Ordem na tela: infantil, adulto, feminino (pedido de Victor, 26/11/2026).
  // Feminino usa o modificador FEM do Extrator; grade feminina própria e tabela de medidas: PENDENTES.
  tamanhos: {
    infantil: ['02', '04', '06', '08', '10', '12', '14', '16'],
    adulto: ['PP', 'P', 'M', 'G', 'GG', 'XG', 'G1', 'G2', 'G3', 'G4', 'G5'],
    feminino: ['PP', 'P', 'M', 'G', 'GG', 'XG', 'G1', 'G2', 'G3', 'G4', 'G5']
  },
  fotosPorProduto: 4,                // espaços de foto na página do produto (os vazios mostram "Foto em breve")
  // Posições [ARQUIVO: Grade Web do Portal Champions ARDOS], sem "árbitro" (não é atleta de time)
  posicoes: ['LINHA', 'GOLEIRO', 'COMISSÃO TÉCNICA', 'OUTRO'],

  // Carrossel dos times [ARQUIVO: motor dos carrosséis do loja_ardos_beta, colecao.js, Beta 001.30]
  carrossel: { compasso: [1, 3, 2, 1], pausaMs: 3000 }
});
