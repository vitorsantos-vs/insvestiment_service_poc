import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';

export interface Provento {
  cliente_id: number;
  ticker: string;
  quantidade: number;
  div_por_acao: number;
  data_pagamento: string;
  total_receber: number;
}

export interface ApiResponse {
  status: string;
  dados: Provento[];
}

// Isso aqui é o que resolve o erro do Injection Token!
@Injectable({
  providedIn: 'root'
})
export class CustodiaService {
  private apiUrl = 'http://localhost:8000/api/custodia';

  constructor(private http: HttpClient) { }

  getPosicaoCliente(clienteId: number): Observable<Provento[]> {
    return this.http.get<ApiResponse>(`${this.apiUrl}/${clienteId}`).pipe(
      map(response => response.dados)
    );
  }
}