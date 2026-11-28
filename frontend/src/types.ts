export type Crop='Tomato'|'Onion'|'Potato';
export type Language='en-IN'|'hi-IN'|'kn-IN'|'mr-IN';
export interface Context{crop:Crop;quantity:number;market:string;costs:Record<string,number>;offer:number|null}
export interface MarketRow{name:string;price:number;cost:number;net:number}
export interface Dataset{mode:'sample'|'official'|'cached';source:string;as_of:string|null;unit:string;reason:string;prices:Record<string,number>;history:number[];source_url:string}
export interface Result{context:Context;rows:MarketRow[];best:MarketRow;baseline:MarketRow;extra:number;data:Dataset;disclaimer:string;intent?:string;answer?:string}
export const initialContext:Context={crop:'Tomato',quantity:500,market:'Kolar',costs:{Kolar:500,Chikkaballapur:900,Bengaluru:1200},offer:null};
export const inr=(n:number)=>new Intl.NumberFormat('en-IN',{style:'currency',currency:'INR',maximumFractionDigits:2}).format(n);