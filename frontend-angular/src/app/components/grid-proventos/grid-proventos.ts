import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { CustodiaService, Provento } from '../../services/custodia.service';

@Component({
  selector: 'app-grid-proventos',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './grid-proventos.html', 
  styleUrls: ['./grid-proventos.css']
})
export class GridProventosComponent implements OnInit {
  dadosOriginais: Provento[] = [];
  dadosExibicao: Provento[] = [];
  
  filtroTicker: string = '';
  colunaOrdenacao: keyof Provento | '' = ''; 
  ordemCrescente: boolean = true;

  clienteSelecionado: number = 1;

  constructor(private custodiaService: CustodiaService) {}

  ngOnInit(): void {
    this.carregarDados(this.clienteSelecionado);
  }

  carregarDados(clienteId: number): void {
    this.custodiaService.getPosicaoCliente(clienteId).subscribe({
      next: (dados: Provento[]) => {
        this.dadosOriginais = dados;
        this.dadosExibicao = [...dados];
      },
      error: (erro: any) => console.error('Erro ao buscar dados:', erro)
    });
  }

  aplicarFiltro(): void {
    if (!this.filtroTicker) {
      this.dadosExibicao = [...this.dadosOriginais];
    } else {
      this.dadosExibicao = this.dadosOriginais.filter(item => 
        item.ticker.toLowerCase().includes(this.filtroTicker.toLowerCase())
      );
    }
  }

  ordenarPor(coluna: keyof Provento): void {
    if (this.colunaOrdenacao === coluna) {
      this.ordemCrescente = !this.ordemCrescente;
    } else {
      this.colunaOrdenacao = coluna;
      this.ordemCrescente = true;
    }

    this.dadosExibicao.sort((a, b) => {
      let valorA = a[coluna];
      let valorB = b[coluna];

      if (valorA < valorB) return this.ordemCrescente ? -1 : 1;
      if (valorA > valorB) return this.ordemCrescente ? 1 : -1;
      return 0;
    });
  }

  get totalGeral(): number {
    return this.dadosExibicao.reduce((acc, curr) => acc + curr.total_receber, 0);
  }

  exportarCSV(): void {
    if (this.dadosExibicao.length === 0) {
      alert("Não há dados para exportar.");
      return;
    }

    const cabecalhos = ['Ativo', 'Qtd Custodia', 'Div. por Acao (R$)', 'Total a Receber (R$)', 'Data Pagamento'];

    const linhas = this.dadosExibicao.map(p => {

      const [ano, mes, dia] = p.data_pagamento.split('-');
      const dataFormatada = `${dia}/${mes}/${ano}`;

      return [
        p.ticker,
        p.quantidade,
        p.div_por_acao.toFixed(2).replace('.', ','),
        p.total_receber.toFixed(2).replace('.', ','),
        dataFormatada
      ].join(';');
    });

    const csvContent = cabecalhos.join(';') + '\n' + linhas.join('\n');

    const blob = new Blob(["\uFEFF" + csvContent], { type: 'text/csv;charset=utf-8;' }); // \uFEFF força o UTF-8 no Excel
    const link = document.createElement('a');
    const url = URL.createObjectURL(blob);
    link.setAttribute('href', url);
    link.setAttribute('download', 'relatorio_proventos_b3.csv');
    link.style.visibility = 'hidden';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  }
}