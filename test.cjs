const assert=require('node:assert/strict')
const html=require('node:fs').readFileSync('index.html','utf8')
class Element{
 value='';children=[]
 append(e){this.children.push(e)}
 replaceChildren(...e){this.children=e}
 add(e){this.append(e)}
}
global.document={createElement:()=>new Element(),getElementById:id=>global[id]}
global.localStorage={}
global.Option=Element
for(let [,id] of html.matchAll(/\bid="(\w+)"/g))global[id]=new Element()
eval(html.split('<script>')[1].split('</script>')[0]+`
assert.equal(base.length,60)
grid.children[0].children[0].children[0].onclick()
let select=grid.children[0].children[0].children[0]
select.value='10';select.onchange()
assert.equal(JSON.parse(localStorage.pioche).own.Azul,10)
go(1)
assert.match(grid.children[0].innerHTML,/Cascadia|Kingdomino|Sagrada|Patchwork/)
go(4)
assert.doesNotMatch(grid.children[0].innerHTML,/<h2>Azul|>tuiles</)
go(5)
assert.match(grid.children[0].innerHTML,/Azul/)
people.value='5';render();assert.equal(grid.children.length,0)
people.value='';go(0);q.value='ile interdite';render();assert.equal(grid.children.length,1)
console.log('OK')
`)
