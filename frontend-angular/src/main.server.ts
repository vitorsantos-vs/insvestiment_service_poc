import { BootstrapContext, bootstrapApplication } from '@angular/platform-browser';
// 1. Mudamos de App para AppComponent
import { AppComponent } from './app/app';
import { config } from './app/app.config.server';

const bootstrap = (context: BootstrapContext) =>
    // 2. Mudamos de App para AppComponent aqui também
    bootstrapApplication(AppComponent, config, context);

export default bootstrap;