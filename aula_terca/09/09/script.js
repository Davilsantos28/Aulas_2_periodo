/*
Tipos de variaveis:
let e var
let = variavel de bloco
var =  variavel de escopo
 */

// const { version, useLayoutEffect } = require("react")

// let nome = "Davi"
// nome = 2

// Comandos de Saída do JS
// document.write= imprime no navegador
// console.log= imprime no devtools
// alert= poup no navegador
//  tipo nome = valor
// = recebe
// == iguala
// === iguala e compara o tipo de variavel
// != diferente
// comando de entrada
// prompt = 

// let Salario = 1200
// let Gradi = 0.05
// let Ir = 0.03

// Salario = (Salario * Gradi) + Salario
// Salario = Salario - (Salario * Ir)

// console.log(Salario)

// let VendasTotal = parseFloat(prompt("Valor Total das vendas:"))
// let Lucro = 0.23

// Lucro = VendasTotal * Lucro
// console.log(Lucro)

// let Nub1 = parseFloat(prompt("Digite o numero 1:"))
// let Nub2 = parseFloat(prompt("Digite o numero 2:"))
// soma = Nub1 + Nub2
// multiplicacao = Nub1 * Nub2
// divisao = Nub1 / Nub2
// subtracao = Nub1 - Nub2

// console.log("Os Valores são: Soma:" + soma + ", multiplicação:" + multiplicacao + ", da Divisão:" + divisao + ", e da subtração:" + subtracao)

let Salario = parseFloat(prompt("Digite o salario:"))
let Gradi = 0.05
let Ir = 0.07

Salario = (Salario * Gradi) + Salario
Salario = Salario - (Salario * Ir)

console.log(Salario)
