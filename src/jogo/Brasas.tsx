const pseudo = (i: number, k: number) => ((i * 73 + k * 37) % 101) / 101;

/** Fagulhas lentas subindo pela cena. Posições fixas para o servidor e o navegador desenharem igual. */
export const Brasas = ({ quantas = 12 }: { quantas?: number }) => (
  <div className="brasas" aria-hidden="true">
    {Array.from({ length: quantas }, (_, i) => {
      const tempo = 8 + pseudo(i, 2) * 8;
      return <i key={i} style={{ left: `${6 + pseudo(i, 1) * 88}%`, top: `${45 + pseudo(i, 4) * 45}%`, width: 2 + (i % 3), height: 2 + (i % 3),
        animationDuration: `${tempo.toFixed(1)}s`, animationDelay: `${(-tempo * pseudo(i, 3)).toFixed(1)}s` }} />;
    })}
  </div>
);
