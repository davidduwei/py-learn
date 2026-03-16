// 测试webpack-upload.ts的功能
const moveSourceMapFiles = require('./webpack-upload.ts');

// 测试移动sourcemap文件
async function testUpload() {
    console.log('开始移动sourcemap文件...');
    await moveSourceMapFiles('./test-dist', './test-sourcemaps');
    console.log('sourcemap文件移动完成！');
}

testUpload();

// 查看结果
const fs = require('fs');
const path = require('path');

console.log('\n源目录结构:');
function listDirectory(dir, indent = 0) {
    const files = fs.readdirSync(dir);
    for (const file of files) {
        const fullPath = path.join(dir, file);
        const stats = fs.statSync(fullPath);
        console.log(' '.repeat(indent) + '- ' + file + (stats.isDirectory() ? '/' : ''));
        if (stats.isDirectory()) {
            listDirectory(fullPath, indent + 2);
        }
    }
}

listDirectory('./test-dist');

console.log('\n目标目录结构:');
try {
    listDirectory('./test-sourcemaps');
} catch (e) {
    console.log('目标目录不存在');
}
