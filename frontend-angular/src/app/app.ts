import { Component } from '@angular/core';
import { GridProventosComponent } from './components/grid-proventos/grid-proventos';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [GridProventosComponent], // Aqui é onde informamos que vamos usar o grid
  templateUrl: './app.html',
  styleUrls: ['./app.css']
})
export class AppComponent {
  title = 'frontend-angular';
}