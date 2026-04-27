import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
// É fundamental que este caminho aponte para o arquivo correto que tem o @Injectable
import { CustodiaService, Provento } from '../../services/custodia.service';

@Component({
  selector: 'app-grid-proventos',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './grid-proventos.html', // ou .component.html dependendo de como você nomeou
  styleUrls: ['./grid-proventos.css']   // ou .component.css
})
export class GridProventosComponent implements OnInit {
  dadosOriginais: Provento[] = [];
  dadosExibicao: Provento[] = [];
  
  filtroTicker: string = '';
  // 2. Correção de tipagem: aceita string vazia OU as chaves da interface Provento
  colunaOrdenacao: keyof Provento | '' = ''; 
  ordemCrescente: boolean = true;

  constructor(private custodiaService: CustodiaService) {}

  ngOnInit(): void {
    this.carregarDados(1);
  }

  carregarDados(clienteId: number): void {
    this.custodiaService.getPosicaoCliente(clienteId).subscribe({
      // 3. Tipagem explícita para o TypeScript Strict Mode
      next: (dados: Provento[]) => {
        this.dadosOriginais = dados;
        this.dadosExibicao = [...dados];
      },
      // 3. Tipagem explícita para o erro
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
}